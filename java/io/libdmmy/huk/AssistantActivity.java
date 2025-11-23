package io.libdmmy.huk;

import android.app.*;
import android.graphics.*;
import android.os.*;
import android.widget.*;
import io.libdmmy.huk.utils.*;

public class AssistantActivity extends Activity {
	AssistantActivity me;
	EditText mPrompt;
	
	@Override
	protected void onCreate(Bundle savedInstanceState) {
		me = this;
		super.onCreate(savedInstanceState);
		
		setShowWhenLocked(true);
		
		RelativeLayout root = this.buildRoot();
		setContentView(root);
	}
	
	@Override
	protected void onStart() {
		super.onStart();
		
		if (this.mPrompt != null) {
			this.mPrompt.requestFocus();
		}
	}
	
	// ===== LAYOUT STUFF =====
	public RelativeLayout buildRoot() {
		RelativeLayout l = new RelativeLayout(me);
		l.setLayoutParams(LayoutUtils.rlmpmp());
		
		l.addView(buildHii());
		l.addView(buildEditText());
		
		return l;
	}
	
	public EditText buildEditText() {
		mPrompt = new EditText(me);
		
		RelativeLayout.LayoutParams lp = LayoutUtils.rlmpwc();
		lp.addRule(RelativeLayout.ALIGN_PARENT_BOTTOM);
		mPrompt.setLayoutParams(lp);
		
		mPrompt.setFocusedByDefault(true);
		
		return mPrompt;
	}
	
	public TextView buildHii() {
		TextView text = new TextView(me);
		
		text.setText("hiiii!!");
		text.setTypeface(Typeface.MONOSPACE);
		text.setTextSize(24);
		
		RelativeLayout.LayoutParams lp = LayoutUtils.rlwcwc();
		lp.addRule(RelativeLayout.CENTER_IN_PARENT);
		
		text.setLayoutParams(lp);
		
		return text;
	}
}
