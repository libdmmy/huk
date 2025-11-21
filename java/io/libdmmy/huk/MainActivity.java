package io.libdmmy.huk;

import android.app.*;
import android.os.*;
import android.widget.*;
import liba.JustClass;

public class MainActivity extends Activity {
	@Override
	public void onCreate(Bundle bundle) {
		super.onCreate(bundle);
		Toast t = Toast.makeText(this, JustClass.getFoo(), Toast.LENGTH_LONG);

		t.show();
	}
}