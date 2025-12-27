package io.libdmmy.huk;

import android.app.Activity;
import android.os.Bundle;
import android.widget.ScrollView;
import io.libdmmy.huk.utils.LayoutUtils;

public class PreferencesActivity extends Activity {
	@Override
	protected void onCreate(Bundle savedInstanceState) {
		super.onCreate(savedInstanceState);
		setContentView(buildRoot());
	}

	private ScrollView buildRoot() {
		ScrollView v = new ScrollView(this);
		v.setLayoutParams(LayoutUtils.rlmpmp());

		return v;
	}
}