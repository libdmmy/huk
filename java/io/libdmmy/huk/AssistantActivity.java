package io.libdmmy.huk;

import android.app.*;
import android.graphics.*;
import android.os.*;
import android.widget.*;
import io.libdmmy.huk.utils.*;

public class AssistantActivity extends Activity {
	AssistantActivity me;
	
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
	}
	
	// ===== LAYOUT STUFF =====
	public RelativeLayout buildRoot() {
		RelativeLayout l = new RelativeLayout(me);
		l.setLayoutParams(LayoutUtils.rlmpmp());
		
		l.addView(buildHii());
		
		return l;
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
